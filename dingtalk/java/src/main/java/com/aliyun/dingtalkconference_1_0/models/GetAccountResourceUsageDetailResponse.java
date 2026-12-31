// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountResourceUsageDetailResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAccountResourceUsageDetailResponseBody body;

    public static GetAccountResourceUsageDetailResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAccountResourceUsageDetailResponse self = new GetAccountResourceUsageDetailResponse();
        return TeaModel.build(map, self);
    }

    public GetAccountResourceUsageDetailResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAccountResourceUsageDetailResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAccountResourceUsageDetailResponse setBody(GetAccountResourceUsageDetailResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAccountResourceUsageDetailResponseBody getBody() {
        return this.body;
    }

}
