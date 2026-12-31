// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetResourceOverviewRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("business")
    public String business;

    public static GetResourceOverviewRequest build(java.util.Map<String, ?> map) throws Exception {
        GetResourceOverviewRequest self = new GetResourceOverviewRequest();
        return TeaModel.build(map, self);
    }

    public GetResourceOverviewRequest setBusiness(String business) {
        this.business = business;
        return this;
    }
    public String getBusiness() {
        return this.business;
    }

}
