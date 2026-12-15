// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class BatchQueryPaymentStatusForLinkRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("corpId")
    public String corpId;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("instanceId")
    public String instanceId;

    @NameInMap("userId")
    public String userId;

    public static BatchQueryPaymentStatusForLinkRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchQueryPaymentStatusForLinkRequest self = new BatchQueryPaymentStatusForLinkRequest();
        return TeaModel.build(map, self);
    }

    public BatchQueryPaymentStatusForLinkRequest setCorpId(String corpId) {
        this.corpId = corpId;
        return this;
    }
    public String getCorpId() {
        return this.corpId;
    }

    public BatchQueryPaymentStatusForLinkRequest setInstanceId(String instanceId) {
        this.instanceId = instanceId;
        return this;
    }
    public String getInstanceId() {
        return this.instanceId;
    }

    public BatchQueryPaymentStatusForLinkRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

}
