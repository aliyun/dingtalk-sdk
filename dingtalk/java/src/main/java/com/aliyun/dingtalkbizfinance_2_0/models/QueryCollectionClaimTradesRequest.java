// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class QueryCollectionClaimTradesRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>202601011200000000001</p>
     */
    @NameInMap("businessId")
    public String businessId;

    public static QueryCollectionClaimTradesRequest build(java.util.Map<String, ?> map) throws Exception {
        QueryCollectionClaimTradesRequest self = new QueryCollectionClaimTradesRequest();
        return TeaModel.build(map, self);
    }

    public QueryCollectionClaimTradesRequest setBusinessId(String businessId) {
        this.businessId = businessId;
        return this;
    }
    public String getBusinessId() {
        return this.businessId;
    }

}
