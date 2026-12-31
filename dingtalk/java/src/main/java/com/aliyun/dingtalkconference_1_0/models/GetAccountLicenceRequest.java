// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountLicenceRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("business")
    public String business;

    public static GetAccountLicenceRequest build(java.util.Map<String, ?> map) throws Exception {
        GetAccountLicenceRequest self = new GetAccountLicenceRequest();
        return TeaModel.build(map, self);
    }

    public GetAccountLicenceRequest setBusiness(String business) {
        this.business = business;
        return this;
    }
    public String getBusiness() {
        return this.business;
    }

}
