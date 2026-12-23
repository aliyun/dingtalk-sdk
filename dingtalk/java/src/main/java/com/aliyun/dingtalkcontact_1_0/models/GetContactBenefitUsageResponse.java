// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class GetContactBenefitUsageResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetContactBenefitUsageResponseBody body;

    public static GetContactBenefitUsageResponse build(java.util.Map<String, ?> map) throws Exception {
        GetContactBenefitUsageResponse self = new GetContactBenefitUsageResponse();
        return TeaModel.build(map, self);
    }

    public GetContactBenefitUsageResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetContactBenefitUsageResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetContactBenefitUsageResponse setBody(GetContactBenefitUsageResponseBody body) {
        this.body = body;
        return this;
    }
    public GetContactBenefitUsageResponseBody getBody() {
        return this.body;
    }

}
