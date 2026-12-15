// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryDingTalkAoneDeviceStatusRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("sn")
    public String sn;

    public static QueryDingTalkAoneDeviceStatusRequest build(java.util.Map<String, ?> map) throws Exception {
        QueryDingTalkAoneDeviceStatusRequest self = new QueryDingTalkAoneDeviceStatusRequest();
        return TeaModel.build(map, self);
    }

    public QueryDingTalkAoneDeviceStatusRequest setSn(String sn) {
        this.sn = sn;
        return this;
    }
    public String getSn() {
        return this.sn;
    }

}
