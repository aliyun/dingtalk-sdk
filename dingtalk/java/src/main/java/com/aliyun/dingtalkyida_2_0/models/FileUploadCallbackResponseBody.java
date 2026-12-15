// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkyida_2_0.models;

import com.aliyun.tea.*;

public class FileUploadCallbackResponseBody extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("result")
    public FileUploadCallbackResponseBodyResult result;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>true</p>
     */
    @NameInMap("success")
    public Boolean success;

    public static FileUploadCallbackResponseBody build(java.util.Map<String, ?> map) throws Exception {
        FileUploadCallbackResponseBody self = new FileUploadCallbackResponseBody();
        return TeaModel.build(map, self);
    }

    public FileUploadCallbackResponseBody setResult(FileUploadCallbackResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public FileUploadCallbackResponseBodyResult getResult() {
        return this.result;
    }

    public FileUploadCallbackResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class FileUploadCallbackResponseBodyResult extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         * 
         * <strong>example:</strong>
         * <p>1234567890123</p>
         */
        @NameInMap("fileUploadId")
        public Long fileUploadId;

        /**
         * <p>This parameter is required.</p>
         * 
         * <strong>example:</strong>
         * <p>attachments/example.txt</p>
         */
        @NameInMap("objectName")
        public String objectName;

        public static FileUploadCallbackResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            FileUploadCallbackResponseBodyResult self = new FileUploadCallbackResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public FileUploadCallbackResponseBodyResult setFileUploadId(Long fileUploadId) {
            this.fileUploadId = fileUploadId;
            return this;
        }
        public Long getFileUploadId() {
            return this.fileUploadId;
        }

        public FileUploadCallbackResponseBodyResult setObjectName(String objectName) {
            this.objectName = objectName;
            return this;
        }
        public String getObjectName() {
            return this.objectName;
        }

    }

}
