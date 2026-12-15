<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models;

use AlibabaCloud\Tea\Model;

class GetUploadCredentialRequest extends Model
{
    /**
     * @example application/pdf
     *
     * @var string
     */
    public $contentType;

    /**
     * @description This parameter is required.
     *
     * @example 合同附件.pdf
     *
     * @var string
     */
    public $fileName;

    /**
     * @description This parameter is required.
     *
     * @example 1048576
     *
     * @var int
     */
    public $fileSize;

    /**
     * @example FORM-5A6B7C8D9E0F1G2H3I4J
     *
     * @var string
     */
    public $formUuid;

    /**
     * @var string
     */
    public $procInstId;

    /**
     * @description This parameter is required.
     *
     * @example 9VB66B81XXXXXXXXXXXXXXXXXXXXXXXX
     *
     * @var string
     */
    public $systemToken;

    /**
     * @description This parameter is required.
     *
     * @example zhangsan123
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'contentType' => 'contentType',
        'fileName' => 'fileName',
        'fileSize' => 'fileSize',
        'formUuid' => 'formUuid',
        'procInstId' => 'procInstId',
        'systemToken' => 'systemToken',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->contentType) {
            $res['contentType'] = $this->contentType;
        }
        if (null !== $this->fileName) {
            $res['fileName'] = $this->fileName;
        }
        if (null !== $this->fileSize) {
            $res['fileSize'] = $this->fileSize;
        }
        if (null !== $this->formUuid) {
            $res['formUuid'] = $this->formUuid;
        }
        if (null !== $this->procInstId) {
            $res['procInstId'] = $this->procInstId;
        }
        if (null !== $this->systemToken) {
            $res['systemToken'] = $this->systemToken;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetUploadCredentialRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['contentType'])) {
            $model->contentType = $map['contentType'];
        }
        if (isset($map['fileName'])) {
            $model->fileName = $map['fileName'];
        }
        if (isset($map['fileSize'])) {
            $model->fileSize = $map['fileSize'];
        }
        if (isset($map['formUuid'])) {
            $model->formUuid = $map['formUuid'];
        }
        if (isset($map['procInstId'])) {
            $model->procInstId = $map['procInstId'];
        }
        if (isset($map['systemToken'])) {
            $model->systemToken = $map['systemToken'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
